from django.db import models
from django.contrib.auth.models import User

# Yeh hamara main model hai - ek note ki definition
class Note(models.Model):
    # Note ka title - zyada se zyada 200 characters
    title = models.CharField(max_length=200)
    
    # Note ka content - jitna bhi lamba ho
    content = models.TextField()
    
    # Note ka rang - default yellow sticky note color
    color = models.CharField(max_length=7, default='#FFFF99')
    
    # Yeh automatically set hota hai jab note pehli baar banta hai
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Yeh har baar update hota hai jab note save hota hai
    updated_at = models.DateTimeField(auto_now=True)
    
    # Har note ka ek owner hoga - Django ke built-in User se linked
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        # Admin panel mein note ka title dikhayega
        return self.title