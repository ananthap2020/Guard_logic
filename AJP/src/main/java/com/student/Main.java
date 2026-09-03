package com.student;

import com.student.dao.StudentDAO;
import com.student.model.Student;
import com.student.model.Department;
import com.student.model.Course;
import com.student.util.HibernateUtil;

public class Main {
    public static void main(String[] args) {
        StudentDAO studentDAO = new StudentDAO();

        try {
            // Create a department
            Department department = new Department();
            department.setDepartmentName("Computer Science");
            department.setDepartmentCode("CS");
            department.setDescription("Computer Science Department");

            // Create a course
            Course course = new Course();
            course.setCourseName("Java Programming");
            course.setCourseCode("CS101");
            course.setCredits(3);
            course.setDescription("Introduction to Java Programming");
            course.setDepartment(department);

            // Create a student
            Student student = new Student();
            student.setFirstName("John");
            student.setLastName("Doe");
            student.setEmail("john.doe@example.com");
            student.setPhoneNumber("1234567890");
            student.setDepartment(department);
            student.getCourses().add(course);

            // Save the student
            studentDAO.saveStudent(student);
            System.out.println("Student saved successfully!");

            // Retrieve and display all students
            System.out.println("\nAll Students:");
            studentDAO.getAllStudents().forEach(s -> 
                System.out.println(s.getFirstName() + " " + s.getLastName())
            );

        } catch (Exception e) {
            e.printStackTrace();
        } finally {
            // Close Hibernate SessionFactory
            HibernateUtil.shutdown();
        }
    }
}