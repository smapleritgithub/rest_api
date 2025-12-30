from django.urls import path,include
from .import views
from rest_framework.routers import DefaultRouter


router=DefaultRouter()
router.register("employees/",views.EmployeeViewSet,basename="employees")
urlpatterns = [
    path("",include(router.urls)),
    path("students/",views.StudentView),
    path("students/<int:pk>/",views.StudentDetailView),
    
    # path("employees/",views.Employee_View.as_view()),
    # path("employees/<int:pk>/",views.EmployeeDetail.as_view())
    
    path("Blogs/",views.BlogView.as_view()),
    path("Comments/",views.CommentView.as_view()),
    path("Blogs/<int:pk>/",views.BlogDetail.as_view()),
    path("Comments/<int:pk>/",views.CommentDetail.as_view())
]
