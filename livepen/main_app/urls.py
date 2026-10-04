from django.urls import path
from .views import (CreateNewAnonymousAccountView, DeleteCustomAnonymousUserView
                    , CheckUserTokenView, AnonymousKeyBackupValidationView, ShotView )


urlpatterns = [
    path("user/create-new-anonymous-account/", CreateNewAnonymousAccountView.as_view(), name="new_anonymous_user_account"),
    path("user/delete/", DeleteCustomAnonymousUserView.as_view(), name="delete_new_user"),
    path("user/check_token/", CheckUserTokenView.as_view(), name="check_user_token"),
    path("user/check-anonymous-key-backedup-validation/", AnonymousKeyBackupValidationView.as_view(), name="check_anonymous_key"),
    path("shots/add/", ShotView.as_view(), name="record_shots"),
]
