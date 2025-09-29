from django.urls import path,include
from .import views
urlpatterns = [
    path('',views.home,name="home"),
    path('course',views.course,name="course"),
    path('student',views.student,name="student"),

    path('add_course',views.add_course,name="add_course"),
    path('add_student',views.add_student,name="add_student"),
    path('show_details',views.show_details,name="show_details"),
    path('edit/<int:pk>',views.edit,name="edit"),
    path('edit_student/<int:pk>',views.edit_student,name="edit_student"),
    path('deletepage/<int:pk>',views.deletepage,name="deletepage")

]