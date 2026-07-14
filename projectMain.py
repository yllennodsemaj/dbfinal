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
        
        # disable comboboxes until box before is valid
        self.cmbSemester.setEnabled(False)
        self.cmbInstructor.setEnabled(False)
        self.cmbDepartment.setEnabled(False)
        
        # set each combobox to activate only when the one before it is valid
        self.cmbYear.currentIndexChanged.connect(self.yearChanged)
        self.cmbSemester.currentIndexChanged.connect(self.semesterChanged)
        self.cmbInstructor.currentIndexChanged.connect(self.instructorChanged)
        
        # connect  buttons
        self.btnAdd.clicked.connect(self.newExpClicked)
        self.btnEdit.clicked.connect(self.editExpClicked) 
        self.btnDelete.clicked.connect(self.delExpClicked)
        self.btnRefresh.clicked.connect(self.refreshClicked)

    def yearChanged(self, index):
        is_valid = index > 0 # checks if a value is selected in year
        self.cmbSemester.setEnabled(is_valid)
        if not is_valid:
            self.cmbSemester.setCurrentIndex(0)
            self.semesterChanged(0) # Cascade disable

    def semesterChanged(self, index):
        is_valid = index > 0 # checks if a value is selected in semester
        self.cmbInstructor.setEnabled(is_valid)
        if not is_valid:
            self.cmbInstructor.setCurrentIndex(0)
            self.instructorChanged(0)

    def instructorChanged(self, index):
        is_valid = index > 0 # checks if value is selected in instructor
        self.cmbDepartment.setEnabled(is_valid)
        
    # set up combo boxes for reports tab
    def loadReportComboboxes(self):
        cursor = self.cnx.cursor()
        # populate year
        cursor.execute("select distinct academic_year from course_database_view order by academic_year")
        for(year,) in cursor:
            self.cmbYear.addItem(str(year))
        # populate semester
        cursor.execute("select distinct semester from course_database_view order by semester")
        for(sem,) in cursor:
            self.cmbSemester.addItem(str(sem))
        # populate instructor
        cursor.execute("select distinct instructor from course_database_view order by instructor")
        for(ins,) in cursor:
            self.cmbInstructor.addItem(str(ins))
        # populate department
        cursor.execute("select distinct department_name from course_database_view order by department_name")
        for(dep,) in cursor:
            self.cmbDepartment.addItem(str(dep))
        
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
        self.refreshReports()
        
    def refreshReports(self):
        cursor = self.cnx.cursor()
        self.tblReport.setRowCount(0)
        # no year selected, show all data
        if(self.cmbYear.currentText() == "Please Select"):
            query = """select academic_year, semester, course_ID, course_name, department_name, 
            instructor, days from course_database_view"""
            cursor.execute(query)
            self.fillReports(cursor)
            
        # only year selected, show all semesters for that year
        elif(self.cmbSemester.currentText() == "Please Select"):
            year = str(self.cmbYear.currentText())
            query = """select academic_year, semester, course_ID, course_name, department_name, instructor, days 
            from course_database_view 
            where academic_year = %s"""
            cursor.execute(query, (year,))
            self.fillReports(cursor)
            
        # year and semester selected, show all instructors and departments for that year & semester
        elif(self.cmbInstructor.currentText() == "Please Select"):
            year = str(self.cmbYear.currentText())
            semester = str(self.cmbSemester.currentText())
            query = """select academic_year, semester, course_ID, course_name, department_name, instructor, days 
            from course_database_view 
            where academic_year = %s and semester = %s"""
            cursor.execute(query, (year, semester))
            self.fillReports(cursor)
            
        # year, semester, instructor selected, show all departments
        elif(self.cmbDepartment.currentText() == "Please Select"):
            year = str(self.cmbYear.currentText())
            semester = str(self.cmbSemester.currentText())
            instructor = str(self.cmbInstructor.currentText())
            query = """select academic_year, semester, course_ID, course_name, department_name, instructor, days 
            from course_database_view 
            where academic_year = %s and semester = %s and instructor = %s"""
            cursor.execute(query, (year, semester, instructor))
            self.fillReports(cursor)
            
        # all filters selected, filter results
        else:
            year = str(self.cmbYear.currentText())
            semester = str(self.cmbSemester.currentText())
            instructor = str(self.cmbInstructor.currentText())
            department = str(self.cmbDepartment.currentText())
            query = """select academic_year, semester, course_ID, course_name, department_name, instructor, days 
            from course_database_view 
            where academic_year = %s and semester = %s and instructor = %s and department_name = %s"""
            cursor.execute(query, (year, semester, instructor, department))
            self.fillReports(cursor)
        
    # shared for loop to fill reports tab
    def fillReports(self, cursor):
        for(academic_year, semester, course_ID, course_name, department_name, instructor, days) in cursor:
            rowCount = self.tblReport.rowCount()
            self.tblReport.insertRow(rowCount)
            self.tblReport.setItem(rowCount, 0, QTableWidgetItem(str(academic_year)))
            self.tblReport.setItem(rowCount, 1, QTableWidgetItem(str(semester)))
            self.tblReport.setItem(rowCount, 2, QTableWidgetItem(str(course_ID)))
            self.tblReport.setItem(rowCount, 3, QTableWidgetItem(str(course_name)))
            self.tblReport.setItem(rowCount, 4, QTableWidgetItem(str(department_name)))
            self.tblReport.setItem(rowCount, 5, QTableWidgetItem(str(instructor)))
            self.tblReport.setItem(rowCount, 6, QTableWidgetItem(str(days)))
                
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
            self.updateCourse(currentRow)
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
        self.loadReportComboboxes()
        self.refresh()

        
    ######     ######     ######     ######     ######     ######     ######     ######        
    # Connect to database !!!!! will need user and password to match your system !!!! #
    ######     ######     ######     ######     ######     ######     ######     ######    
        
    def connect(self):
        self.cnx = mysql.connector.connect(user = "root", password = "password", host = "127.0.0.1", database = "final_project")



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