from django import forms

class ChallengeForm(forms.Form):
    user_input = forms.CharField(
        label="Your input",
        widget=forms.Textarea(attrs={
            "rows": 4,
            "placeholder": "Enter your text or values here...",
        }),
        strip=True,
    )

    def clean_user_input(self):
        value = self.cleaned_data["user_input"].strip()
        if not value:
            raise forms.ValidationError("Please enter a value before submitting.")
        return value
