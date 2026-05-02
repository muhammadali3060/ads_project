from django.urls import path

from .views import (all_ads,ads_detail,ads_by_category,ads_create,ads_update,ads_delete,
                    created_comment,update_comment,delete_comment,add_adsmark)


urlpatterns=[
    path('',all_ads,name='ads'),
    path('ads/<int:pk>', ads_detail,name='ads_detail'),

    path('ads/<int:pk>/update/', ads_update,name='ads_update'),

    path('ads/<int:pk>/delete/', ads_delete,name='ads_delete'),

    path('ads/create/', ads_create,name='ads_create'),
    path('categories/<int:category_id>/',ads_by_category,name='ads_by_category'),

    path('ads/add/comment/<int:ads_id>/',created_comment,name='created_comment'),
    path('ads/add/comment/update/<int:comment_id>/',update_comment,name='update_comment'),
    path('ads/add/comment/delete/<int:comment_id>/<int:ads_id>/',delete_comment,name='delete_comment'),

    path('ads/add/adsmark/<int:ads_id>/',add_adsmark,name='add_adsmark')
]