from django.contrib import admin

# Register your models here.
from .models import FeesReport,FeesReceipt,AcademicYear, FeeType, FeeHead, FeeInstallmentPlan, BankDetails

admin.site.register(AcademicYear)
admin.site.register(FeeType)
admin.site.register(FeeHead)
admin.site.register(FeeInstallmentPlan)
admin.site.register(BankDetails)
admin.site.register(FeesReceipt)
admin.site.register(FeesReport)
