from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Class)
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(SubjectCombination)
admin.site.register(Result)
admin.site.register(Notice)