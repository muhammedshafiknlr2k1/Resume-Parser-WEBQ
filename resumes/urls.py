from django.urls import path
from .views import ResumeUploadAPI, upload_page, EmployeeCreateAPI


urlpatterns = [
    path("", upload_page, name="upload_page"),
    path("api/upload/", ResumeUploadAPI.as_view()),
    path("api/employee/create/", EmployeeCreateAPI.as_view()),
]