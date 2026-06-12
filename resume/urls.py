from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'create/',
        views.create_resume,
        name='create_resume'
    ),

    path(
        'list/',
        views.resume_list,
        name='resume_list'
    ),

    path(
        'preview/<int:id>/',
        views.preview_resume,
        name='preview_resume'
    ),

    path(
        'edit/<int:id>/',
        views.edit_resume,
        name='edit_resume'
    ),

    path(
        'delete/<int:id>/',
        views.delete_resume,
        name='delete_resume'
    ),

    path(
        'download/<int:id>/',
        views.download_pdf,
        name='download_pdf'
    ),

]