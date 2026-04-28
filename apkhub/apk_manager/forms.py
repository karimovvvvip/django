from django import forms
from .models import APK
from core.models import Category


class APKForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        widget=forms.Select(attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'})
    )

    class Meta:
        model = APK
        fields = [
            'name', 'category', 'version', 'file_size', 'android_version',
            'short_description', 'full_description', 'icon', 'screenshot1',
            'screenshot2', 'screenshot3', 'download_url', 'is_mod', 'is_featured'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'}),
            'version': forms.TextInput(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'}),
            'file_size': forms.TextInput(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'}),
            'android_version': forms.TextInput(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'}),
            'short_description': forms.Textarea(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2', 'rows': 3}),
            'full_description': forms.Textarea(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2', 'rows': 5}),
            'download_url': forms.URLInput(
                attrs={'class': 'w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2'}),
            'is_mod': forms.CheckboxInput(attrs={'class': 'mr-2'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'mr-2'}),
        }