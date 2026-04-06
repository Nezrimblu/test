from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Соусы', 'Соусы'),
        ('Шаурма', 'Шаурма'),
        ('Напитки', 'Напитки'),
        ('Фритюр', 'Фритюр'),
        ('Осетинский пирог', 'Осетинский пирог'),
    ]
    
    title = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name='Изображение')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='шаурма', verbose_name='Категория')
    stock = models.PositiveIntegerField(default=0, verbose_name='В наличии')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']


class Article(models.Model):
    """Модель для статей/новостей"""
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')
    image = models.ImageField(upload_to='articles/', blank=True, null=True, verbose_name='Изображение')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    is_published = models.BooleanField(default=True, verbose_name='Опубликовано')
    
    CONTENT_TYPES = [
        ('article', 'Статья'),
        ('news', 'Новость'),
        ('faq', 'Часто задаваемые вопросы'),
    ]
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPES, default='article', verbose_name='Тип контента')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Статья/Новость'
        verbose_name_plural = 'Статьи/Новости'
        ordering = ['-created_at']


class FAQ(models.Model):
    """Модель для часто задаваемых вопросов"""
    question = models.CharField(max_length=300, verbose_name='Вопрос')
    answer = models.TextField(verbose_name='Ответ')
    order = models.PositiveIntegerField(default=0, verbose_name='Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Активно')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'Часто задаваемый вопрос'
        verbose_name_plural = 'Часто задаваемые вопросы'
        ordering = ['order']


class CompanyInfo(models.Model):
    """Модель для информации о компании"""
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')
    image = models.ImageField(upload_to='company/', blank=True, null=True, verbose_name='Изображение')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')
    email = models.EmailField(blank=True, verbose_name='Email')
    address = models.CharField(max_length=300, blank=True, verbose_name='Адрес')
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Информация о компании'
        verbose_name_plural = 'Информация о компании'