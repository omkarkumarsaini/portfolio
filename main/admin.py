from django import forms
from django.contrib import admin

from .models import Certificate, Message, Project, Skill

MAX_BYTES = 2 * 1024 * 1024
SIGNATURES = {b"\x89PNG\r\n\x1a\n": "image/png", b"\xff\xd8\xff": "image/jpeg", b"%PDF-": "application/pdf"}


class UploadForm(forms.ModelForm):
    upload = forms.FileField(required=False, help_text="JPG, PNG or PDF, up to 2 MB. Projects: use JPG or PNG.")

    def clean_upload(self):
        file = self.cleaned_data.get("upload")
        if not file:
            return None
        if file.size > MAX_BYTES:
            raise forms.ValidationError("The file must be 2 MB or smaller.")
        data = file.read()
        for start, kind in SIGNATURES.items():
            if data.startswith(start):
                if kind == "application/pdf" and self._meta.model is Project:
                    raise forms.ValidationError("Use a JPG or PNG screenshot for a project.")
                return data, kind
        raise forms.ValidationError("Only JPG, PNG or PDF files are allowed.")

    def save(self, commit=True):
        if self.cleaned_data.get("upload"):
            self.instance.file_data, self.instance.file_type = self.cleaned_data["upload"]
        return super().save(commit)


class UploadAdmin(admin.ModelAdmin):
    form = UploadForm
    exclude = ["file_data", "file_type"]


admin.site.register([Project, Certificate], UploadAdmin)
admin.site.register([Skill, Message])
