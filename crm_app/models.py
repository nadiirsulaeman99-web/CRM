from django.db import models

# Catetory
class Category(models.Model):
    name = models.CharField(max_length=30)
    create_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
# Recon
class Record(models.Model):
    first_name = models.CharField   (max_length=30)
    last_name  = models.CharField   (max_length=30)
    phone      = models.IntegerField()
    tall       = models.IntegerField()
    wedight    = models.IntegerField()
    address    = models.CharField   (max_length=30)
    create_at  = models.DateField(auto_now_add=True)
    category   = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.first_name + ' ' + self.last_name


