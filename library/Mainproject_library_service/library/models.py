from django.db import models

class LibraryCard(models.Model):
    student_user_id = models.IntegerField(default=0)      # user_id from Auth (Student)
    parent_user_id = models.IntegerField(default=0)    
    card_number = models.CharField(max_length=30, unique=True)
    student_name = models.CharField(max_length=100,default="student")
    roll_no = models.CharField(max_length=10, default="UNKNOWN")
    student_class = models.CharField(max_length=20, default="1")   # <-- Default Added Here!
    division = models.CharField(max_length=5, default="A")
    join_date = models.DateField()
    expire_date = models.DateField()
    image = models.ImageField(upload_to="student_photos/", null=True, blank=True)

    def __str__(self):
        return f"{self.card_number} ({self.student_name})"

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    rack_number = models.CharField(max_length=10)
    book_number = models.CharField(max_length=20)
    isbn_number = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title

class BookIssue(models.Model):
    card = models.ForeignKey(LibraryCard, on_delete=models.CASCADE, related_name="issues")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="issues")
    issue_date = models.DateField()
    expected_return_date = models.DateField()
    is_returned = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.book.title} issued to {self.card.student_name} on {self.issue_date}"

class BookReturn(models.Model):
    issue = models.OneToOneField(BookIssue, on_delete=models.CASCADE, related_name="return_record")
    return_date = models.DateField()

    def __str__(self):
        return f"{self.issue.book.title} returned by {self.issue.card.student_name} on {self.return_date}"

class BookRequest(models.Model):
    card = models.ForeignKey(LibraryCard, on_delete=models.CASCADE, related_name="requests")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="requests")
    request_date = models.DateField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("rejected", "Rejected")
        ],
        default="pending"
    )

    def __str__(self):
        return f"{self.card.student_name} requests {self.book.title} ({self.status})"
