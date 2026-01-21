from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='choreboard'),
    path('<int:day_range>', views.index),
    path('tick/<int:chore_id>:<int:doer_id>', views.tick),
    path('tick/<int:chore_id>:<int:doer_id>:<str:tick_time>', views.tick_specific),
    path('untick/<int:chore_id>:<int:doer_id>:<str:tick_time>', views.untick_specific),
]
