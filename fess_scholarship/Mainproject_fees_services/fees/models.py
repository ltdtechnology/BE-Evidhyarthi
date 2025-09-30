from django.db import models

class AcademicYear(models.Model):
    year = models.CharField(max_length=20, unique=True)
    start_date = models.DateField()
    end_date = models.DateField()
    def __str__(self):
        return self.year

class FeeType(models.Model):
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE, related_name='fee_types')
    academic_level = models.CharField(max_length=50)
    grade = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"{self.academic_year.year} - {self.academic_level} - {self.grade}"

class FeeHead(models.Model):
    fee_type = models.ForeignKey(FeeType, on_delete=models.CASCADE, related_name='fee_heads')
    label = models.CharField(max_length=100)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    def __str__(self):
        return f"{self.label} ({self.fee_type})"

class FeeInstallmentPlan(models.Model):
    fee_type = models.ForeignKey(FeeType, on_delete=models.CASCADE, related_name='installment_plans')
    name = models.CharField(max_length=100)
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    grace_period = models.PositiveIntegerField(default=0, help_text="in days")
    late_fee_type = models.CharField(max_length=30, choices=[('fixed','Fixed'),('percentage','Percentage')], blank=True)
    late_fee_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    late_fee_frequency = models.CharField(max_length=20, choices=[('oneTime','One Time'),('perDay','Per Day')], blank=True)
    def __str__(self):
        return f"{self.name} ({self.fee_type})"

class BankDetails(models.Model):
    beneficiary_name = models.CharField(max_length=100)
    bank_name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=30)
    account_type = models.CharField(max_length=30)
    ifsc_code = models.CharField(max_length=20)
    branch_address = models.TextField()
    def __str__(self):
        return f"{self.beneficiary_name} ({self.bank_name})"




from django.db import models

class FeesReceipt(models.Model):
    student_name = models.CharField(max_length=100)
    admission_no = models.CharField(max_length=30)
    class_section = models.CharField(max_length=30)
    receipt_no = models.CharField(max_length=50, unique=True)
    ref_no = models.CharField(max_length=50, blank=True, null=True)
    receipt_date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    net_payable = models.DecimalField(max_digits=10, decimal_places=2)
    fees_type = models.CharField(max_length=50, default="Single Payment")
    fee_details = models.JSONField(default=list)  # e.g. [{"fee_type":"Tuition","amount":2000}, ...]
    stamp_image = models.ImageField(upload_to="stamps/", blank=True, null=True)
    # Add fields as needed for your receipt UI!

    def __str__(self):
        return f"{self.student_name} - {self.receipt_no}"


from django.db import models

class FeesReport(models.Model):
    adm_no = models.CharField(max_length=20)
    roll_no = models.CharField(max_length=10)
    student_name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=10)
    division = models.CharField(max_length=10)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    last_date = models.DateField()
    
    STATUS_CHOICES = [
        ("Paid", "Paid"),
        ("Unpaid", "Unpaid"),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.student_name} ({self.adm_no})"
