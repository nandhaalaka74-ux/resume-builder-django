from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .forms import ResumeForm, RegisterForm
from .models import Resume


def home(request):
    return render(request, 'home.html')


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


@login_required
def create_resume(request):

    if request.method == 'POST':

        form = ResumeForm(request.POST)

        if form.is_valid():

            resume = form.save(commit=False)

            resume.user = request.user

            resume.save()

            return redirect(
                'preview_resume',
                id=resume.id
            )

    else:

        form = ResumeForm()

    return render(
        request,
        'create_resume.html',
        {'form': form}
    )


@login_required
def resume_list(request):

    resumes = Resume.objects.filter(
        user=request.user
    )

    return render(
        request,
        'resume_list.html',
        {'resumes': resumes}
    )


@login_required
def preview_resume(request, id):

    resume = get_object_or_404(
        Resume,
        id=id,
        user=request.user
    )

    return render(
        request,
        'preview_resume.html',
        {'resume': resume}
    )


@login_required
def edit_resume(request, id):

    resume = get_object_or_404(
        Resume,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ResumeForm(
            request.POST,
            instance=resume
        )

        if form.is_valid():

            form.save()

            return redirect(
                'preview_resume',
                id=resume.id
            )

    else:

        form = ResumeForm(
            instance=resume
        )

    return render(
        request,
        'edit_resume.html',
        {'form': form}
    )


@login_required
def delete_resume(request, id):

    resume = get_object_or_404(
        Resume,
        id=id,
        user=request.user
    )

    resume.delete()

    return redirect('resume_list')


@login_required
def download_pdf(request, id):

    resume = get_object_or_404(
        Resume,
        id=id,
        user=request.user
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename="{resume.full_name}.pdf"'
    )

    pdf = canvas.Canvas(response)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(100, 800, resume.full_name)

    pdf.setFont("Helvetica", 12)

    pdf.drawString(100, 770, f"Email: {resume.email}")
    pdf.drawString(100, 750, f"Phone: {resume.phone}")

    pdf.drawString(100, 710, "Summary:")
    pdf.drawString(100, 690, resume.summary)

    pdf.drawString(100, 650, "Education:")
    pdf.drawString(100, 630, resume.education)

    pdf.drawString(100, 590, "Skills:")
    pdf.drawString(100, 570, resume.skills)

    pdf.drawString(100, 530, "Projects:")
    pdf.drawString(100, 510, resume.projects)

    pdf.drawString(100, 470, "Experience:")
    pdf.drawString(100, 450, resume.experience)

    pdf.showPage()
    pdf.save()

    return response