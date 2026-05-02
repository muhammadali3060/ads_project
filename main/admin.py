from django.contrib import admin


from .models import Category,Ads,Comment,AdsMark,Publisher,Author



admin.site.register(Category)
admin.site.register(Ads)
admin.site.register(Comment)
admin.site.register(AdsMark)
admin.site.register(Publisher)
admin.site.register(Author)

