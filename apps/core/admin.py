from django.contrib import admin
from ..academics.models import *
from ..teachers.models import *
from ..students.models import *


admin.site.register([Teacher,Student,Subject])