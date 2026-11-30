from django import forms
from . import models, parser_read

class ParserForm(forms.Form):
    MEDIA_CHOICES = (
        ('read', 'LoveRead'),
    )
    media_type = forms.ChoiceField(choices=MEDIA_CHOICES)

    class Meta:
        fields = [
            "media_type"
        ]
        
    def parser_data(self):
        if self.cleaned_data['media_type'] == 'read':
            read_file = parser_read.parsing_read()

            for i in read_file:
                models.ReadModel.objects.create(**i)
