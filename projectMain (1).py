import sys

from PyQt5.QtWidgets import QApplication, QTabWidget, QDialog, QMessageBox, QMainWindow, QTableWidgetItem, QFileDialog
import mysql.connector
from datetime import datetime


from mainWindowV4 import Ui_MainWindow
from finalExpDialog import Ui_Dialog    




class EditDialog(QDialog, Ui_Dialog):
    def __init__(self, parent=None, values=None):
        super().__init__(parent) 
        self.setupUi(self)       
        
        if values:
            self.setValues(values)
            
    def setValues(self, listValues):
        
        self.txtAcademicYear.setText(listValues[0])
        self.txtCourseName.setText(listValues[1])
        self.txtCourseID.setText(listValues[2])
        self.cmbSemester.setCurrentText(listValues[3])
        self.cmbDays.setCurrentText(listValues[4])
        self.cmbInstructor.setCurrentText(listValues[5])
        self.cmbDepartmentID.setCurrentText(listValues[6])

    def getValues(self):
        return [
            self.txtAcademicYear.text(),
            self.txtCourseName.text(),
            self.txtCourseID.text(),
            self.cmbSemester.currentText(),
            self.cmbDays.currentText(),
            self.cmbInstructor.currentText(),
            self.cmbDepartmentID.currentText()
        ]
    
class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setupDatabase()

        # connect  buttons
        self.btnAdd.clicked.connect(self.newExpClicked)
        self.btnEdit.clicked.connect(self.editExpClicked)
        self.btnDelete.clicked.connect(self.delExpClicked)
        self.btnRefresh.clicked.connect(self.refreshClicked)

    # load distinct query rows into combo boxes for the edit and add dialog   
    def setupComboBox(self, dialog):
        cursor = self.cnx.cursor()

        dialog.cmbSemester.clear()
        cursor.execute("select distinct semester from course_database_view order by semester")
        for (semester,) in cursor:
            dialog.cmbSemester.addItem(semester)

        dialog.cmbDays.clear()
        cursor.execute("select distinct days from course_database_view order by days")
        for (days,) in cursor:
            dialog.cmbDays.addItem(days)

        dialog.cmbInstructor.clear()
        cursor.execute("select distinct instructor from course_database_view order by instructor")
        for (instructor,) in cursor:
            dialog.cmbInstructor.addItem(instructor)

        dialog.cmbDepartmentID.clear()
        cursor.execute("select distinct department_name from course_database_view order by department_name")
        for (department_name,) in cursor:
            dialog.cmbDepartmentID.addItem( department_name)

        cursor.close()


    


##################### EVENTS #######################

    #calls refresh
    def refreshClicked(self):
        self.refresh()

   # Add course button clicked on Admin tab
    def newExpClicked(self):
        dialog = EditDialog(self)
        # reload the combo box choices
        self.setupComboBox(dialog) 
        result = dialog.exec_()
        if result == 1:
            listValues = dialog.getValues()
            self.insertCourse(listValues)
            self.refresh()
        
    

    # Edit course button clicked on Admin tab        
    def editExpClicked(self):
        currentRow = self.tblAdmin.currentRow()
        if currentRow == -1:
            QMessageBox.warning(None, "Select Row", "Select a row first")
            return
        listValues = [
            self.tblAdmin.item(currentRow, 0).text(),
            self.tblAdmin.item(currentRow, 3).text(),
            self.tblAdmin.item(currentRow, 2).text(),
            self.tblAdmin.item(currentRow, 1).text(),
            self.tblAdmin.item(currentRow, 6).text(),
            self.tblAdmin.item(currentRow, 4).text(),
            self.tblAdmin.item(currentRow, 5).text()
            
        ]
        print(listValues)
        dialog = EditDialog(self)
        self.setupComboBox(dialog)
        dialog.setValues(listValues)
        result = dialog.exec_()

        if result == 1:
            listValues = dialog.getValues()
            self.updateCourse(currentRow, listValues)
            dialog.setValues(listValues)
            self.refresh()
    

    # Delete course button clicked on Admin tab        
    def delExpClicked(self):
        currentRow = self.tblAdmin.currentRow()
        if currentRow == -1:
            QMessageBox.warning(None, "Select Row", "Select a row first")
            return
        
        answer = QMessageBox.question(None, "Delete Row", "Are you sure you want to delete this row?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if answer == QMessageBox.StandardButton.Yes:
            ID = self.tblAdmin.item(currentRow, 2).text() #selects course_ID  and semester 
            Semester = self.tblAdmin.item(currentRow, 1).text() 
            self.deleteCourse(ID, Semester)
            self.refresh()
        
    
    def refresh(self):
        self.tblAdmin.setRowCount(0)
        cursor = self.cnx.cursor()

        #refresh admin Qtablewidget. Add updates to other tabs!!!!!

        cursor.execute("select academic_year, semester, course_Id, course_name,  instructor, department_name, days from course_database_view order by course_name")
        for(academic_year, semester, course_ID, course_name,
          instructor, department_name, days) in cursor:
            rowCount = self.tblAdmin.rowCount()
            self.tblAdmin.insertRow(rowCount)
            
            self.tblAdmin.setItem(rowCount, 0, QTableWidgetItem(str(academic_year)))
            self.tblAdmin.setItem(rowCount, 1, QTableWidgetItem(semester))
            self.tblAdmin.setItem(rowCount, 2, QTableWidgetItem(str(course_ID)))
            self.tblAdmin.setItem(rowCount, 3, QTableWidgetItem(course_name))
            self.tblAdmin.setItem(rowCount, 4, QTableWidgetItem(instructor))
            self.tblAdmin.setItem(rowCount, 5, QTableWidgetItem(department_name))
            self.tblAdmin.setItem(rowCount, 6, QTableWidgetItem(days))
            
    
        cursor.close()

    #############################
    #           Database        #
    #############################

    # Setup database connection
    def setupDatabase(self):
        self.connect()
        self.refresh()

        
    ######     ######     ######     ######     ######     ######     ######     ######        
    # Connect to database !!!!! will need user and password to match your system !!!! #
    ######     ######     ######     ######     ######     ######     ######     ######    
        
    def connect(self):
        self.cnx = mysql.connector.connect(user = "root", password = "12345678", host = "127.0.0.1", database = "final_project")



    def insertCourse(self, a_listValues):
        
        cursor = self.cnx.cursor()

        

        #combobox shows department_name but courses table needs department_ID hence 
                                                                                # |
                                                                                # V
        query1 = ("select department_ID from departments where department_name = %s") 
        values = []
        values.append((a_listValues[6]))                                                                     
        cursor.execute(query1, values)
        department_ID_list = [] #creates a single value list  department_ID to store the returned query value
        for row in cursor: 
            department_ID_list.append(row[0])
        department_ID = department_ID_list[0]
           

        query2 = ("Insert into courses (course_name, department_ID) values (%s, %s)")
        values = [ a_listValues[1], department_ID]
        cursor.execute(query2, values)

        query3 = ("Insert into schedule_time (days) values (%s)")
        values = [a_listValues[4]]
        cursor.execute(query3, values)

        query4 = ("select instructor_ID from instructors where Concat(first_name, ' ', last_name) = %s")
        values = []
        values.append((a_listValues[5]))
        cursor.execute(query4, values)
        instructor_ID_list = [] #creates a single value list instructor_ID to store the returned query value
        for row in cursor:
            instructor_ID_list.append(row[0])
        instructor_ID = instructor_ID_list[0]
        
        query5 = ("Insert into course_offerings (academic_year, semester, instructor_ID) values (%s, %s, %s)")
        values = [a_listValues[0], a_listValues[3], instructor_ID]
        cursor.execute(query5, values)

        self.cnx.commit()
        cursor.close()


    # Update an edited Course   
    def updateCourse(self,currentrow, a_listValues):

        # view cannot be changed hence all other tables need to be updated 
        old_ID = self.tblAdmin.item(currentrow, 2).text()  # Get the old course_ID from the table before change is applied
        old_semester = self.tblAdmin.item(currentrow, 1).text()
        
        cursor = self.cnx.cursor()

        query1 = ("Update courses  Set course_Id = %s, course_name = %s  where course_Id = %s")
        values = [
            a_listValues[2], 
            a_listValues[1],
            old_ID #where condition 
        ]
        cursor.execute(query1, values) 

        query2 = ("update course_offerings set academic_year = %s, semester = %s where course_ID = %s and semester = %s")
        values = [
            a_listValues[0],    # academic_year
            a_listValues[3],    # new semester
            old_ID, #where condition 
            old_semester
        ]
        cursor.execute(query2, values)

        query3 = ("update schedule_time set days = %s where offering_ID = %s and semester = %s")
        values = [
            a_listValues[4],    # days
            
            old_ID, #where condition 
            old_semester
        ]
        cursor.execute(query3, values)



        query4 = ("update course_offerings set instructor_ID = (select instructor_ID from instructors where Concat(first_name, ' ', last_name) = %s) "
                "where course_ID = %s and semester = %s")

        values = [
            a_listValues[5],    # instructor full name from combo box
            old_ID,             # where condition
            old_semester
        ]
        cursor.execute(query4, values)


        # update department assignment
        query5 = ("update courses set department_ID = "
                "(select department_ID from departments "
                "where department_name = %s) "
                "where course_ID = %s")

        values = [
            a_listValues[6],    # department name from combo box
            old_ID              # where condition
        ]
        cursor.execute(query5, values)
         
        self.cnx.commit()
        cursor.close()

    # Delete an course    
    def deleteCourse(self, a_ID, semester):
        cursor = self.cnx.cursor()
        
        query = ("Delete from course_offerings "
                 "Where course_ID = %s And semester = %s")
        
        values = []
        values.append(a_ID) # turns arguments into a list
        values.append(semester)
        cursor.execute(query, values)
        
        self.cnx.commit()
        cursor.close()



if __name__ == "__main__":
    # Create the application instance
    app = QApplication(sys.argv)
    
    # Create and show the main window
    window = MainWindow()
    window.show()
    
    # Run the application event loop
    sys.exit(app.exec_())