from django import forms
from myapp.models import *

class Departmentform(forms.ModelForm):
    class Meta:
        model=DepartmentModel
        fields='__all__'


class InfoModelForm(forms.ModelForm):
    class Meta:
        model=InfoModel
        fields='__all__'