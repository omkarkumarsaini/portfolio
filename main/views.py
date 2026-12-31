from django.contrib import messages
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import Certificate, Project, Skill


def home(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thank you, your message has been sent.")
        return redirect("home")
    return render(request, "home.html", {
        "projects": Project.objects.defer("file_data"),
        "certificates": Certificate.objects.defer("file_data"),
        "skills": Skill.objects.all(),
        "form": form,
    })


def uploaded_file(request, kind, pk):
    model = {"project": Project, "certificate": Certificate}.get(kind)
    if model is None:
        raise Http404
    item = get_object_or_404(model, pk=pk)
    if not item.file_data:
        raise Http404
    return HttpResponse(bytes(item.file_data), content_type=item.file_type)
