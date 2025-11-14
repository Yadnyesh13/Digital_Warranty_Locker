from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Warranty


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class WarrantyUploadForm(forms.ModelForm):
    class Meta:
        model = Warranty
        fields = ('item_name', 'expiry_date', 'file')
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_file(self):
        f = self.cleaned_data.get('file')
        if not f:
            return f

        # Basic validations
        allowed_content_types = ('application/pdf', 'image/jpeg', 'image/png')
        max_size = 5 * 1024 * 1024  # 5 MB

        content_type = getattr(f, 'content_type', None)
        if content_type and content_type not in allowed_content_types:
            raise forms.ValidationError('Unsupported file type. Allowed: PDF, JPG, PNG.')

        if f.size > max_size:
            raise forms.ValidationError('File too large. Maximum size is 5 MB.')

        # Optional: check extension
        name = f.name.lower()
        if not (name.endswith('.pdf') or name.endswith('.jpg') or name.endswith('.jpeg') or name.endswith('.png')):
            raise forms.ValidationError('File extension not allowed. Use .pdf, .jpg or .png')

        return f
