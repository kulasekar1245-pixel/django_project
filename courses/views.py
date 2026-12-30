from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Course
from .forms import CourseForm


def course_list(request):
    courses = Course.objects.all()

    return render(
        request,
        'courses/course_list.html',
        {'courses': courses}
    )


def course_create(request):
    form = CourseForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Course added successfully!')
        return redirect('course_list')

    return render(
        request,
        'courses/course_form.html',
        {'form': form, 'title': 'Add Course'}
    )


def course_update(request, id):
    course = get_object_or_404(Course, id=id)

    form = CourseForm(request.POST or None, instance=course)

    if form.is_valid():
        form.save()
        messages.success(request, 'Course updated successfully!')
        return redirect('course_list')

    return render(
        request,
        'courses/course_form.html',
        {'form': form, 'title': 'Edit Course'}
    )


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == "POST":
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('course_list')

    return render(
        request,
        'courses/course_delete.html',
        {'course': course}
    )