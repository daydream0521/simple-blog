from django.db import models

# Create your models here.
# Category
# ├── id
# └── name
#
#
# Post
# ├── id
# ├── title
# ├── content
# ├── created_at
# ├── updated_at
# └── category
# category:post = 1:N
class Category(models.Model):
    name = models.CharField(max_length=100)

    # 添加__str__可以让我们使用djadmin的时候看到的并非对象本身而是其返回的值
    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.PROTECT)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    tags = models.ManyToManyField(Tag)
    # 文件本身存储在项目中，但是数据库只存储器相对路径，此需要pillow库
    cover = models.ImageField(
        upload_to='covers/',
        blank=True,
        null=True,)
    likes = models.PositiveIntegerField(default=0)
    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

class ArticleImage(models.Model):
    image = models.ImageField(upload_to='article_images/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.image.name