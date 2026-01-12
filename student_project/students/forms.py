from django import forms
from .models import Student
import re


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = '__all__'
        labels = {
            'name': 'Full Name',
            'university_id': 'University ID',
            'national_id': 'National ID ',
            'mobile': 'Mobile Number',
            'address': 'Address',
            'date_of_birth': 'Date of Birth',
            'image': 'Image',
        }

    def clean_name(self):
        name = self.cleaned_data['name']
        if not re.match(r'^[A-Za-z\s]+$', name):
            raise forms.ValidationError("Name must contain letters only.")
        return name

    def clean_university_id(self):
        uid = str(self.cleaned_data['university_id'])
        if len(uid) != 9 or uid[0] not in ['1', '2']:
            raise forms.ValidationError("University ID must be 9 digits and start with 1 or 2.")
        return self.cleaned_data['university_id']

    def clean_national_id(self):
        nid = str(self.cleaned_data['national_id'])
        if len(nid) != 9 or nid[0] not in ['9', '8', '4']:
            raise forms.ValidationError("ID Number must be 9 digits and start with 9, 8, or 4.")
        return self.cleaned_data['national_id']

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if not re.match(r'^(059|056)\d{7}$', mobile):
            raise forms.ValidationError("Mobile must start with 059 or 056 and be 10 digits.")
        return mobile

    def clean_image(self):
        image = self.cleaned_data['image']
        if image:
            if not image.name.endswith(('jpg', 'png', 'jpeg')):
                raise forms.ValidationError("Image must be JPG, JPEG or PNG only.")
        return image
