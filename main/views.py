from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Project, Skill


def home(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thank you, your message has been sent.")
        return redirect("home")
    return render(request, "home.html", {
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "form": form,
    })
