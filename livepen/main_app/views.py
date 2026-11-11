from django.shortcuts import render
from datetime import datetime
from rest_framework import status
from rest_framework import views
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.http import HttpResponse
from .models import (Shot, CustomAnonymousUser)
from custom_global_code.custom_algos import (get_actual_timestamp_in_millisec, generate_n_random_chars_as_code)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated



class ShotView(views.APIView):
    def post(self, request, format=None):
        try:
            user = request.user
            if (user and user.id):
                photo = request.data.get('photo')
                index_shot = request.data.get('index_shot')
                session_timestamp = request.data.get('session_timestamp')
                date_shot = request.data.get('date_shot')
                # converting to correct types
                if (not (index_shot is None)):
                    index_shot = int(index_shot)
                if (not (session_timestamp is None)):
                    session_timestamp = int(session_timestamp)
                if (not (date_shot is None)):
                    date_shot = datetime.fromtimestamp(int(date_shot) / 1000)
                if (photo is None) or (index_shot is None) or (session_timestamp is None) or (date_shot is None):
                    return Response('error', status=status.HTTP_400_BAD_REQUEST)

                # safe saving the shot now
                new_shot = Shot.objects.create(url_image=photo
                    , date_shot = date_shot, index_shot = index_shot
                    , session_timestamp = session_timestamp , user = user)

                return Response('success', status = status.HTTP_201_CREATED)

            return Response('error', status = status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(str(e))
            return Response('error', status = status.HTTP_400_BAD_REQUEST)


class CheckUserTokenView(views.APIView):
    def get(self, request, format = None):
        try:
            user = request.user
            if (user and user.id):
                print("Valid Token Evaluation")
                return Response("Valid Token", status = status.HTTP_200_OK)
            else:
                print("Invalid Token Evaluation")
                return Response("Invalid Token", status = status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print("Invalid Token Evaluation")
            print(str(e))
            return Response("Invalid Token", status = status.HTTP_400_BAD_REQUEST)


@permission_classes((AllowAny,))
class CreateNewAnonymousAccountView(views.APIView):
    def get(self, request, format = None):
        try:
            new_unique_anonymous_key = str(get_actual_timestamp_in_millisec()) + '-' + generate_n_random_chars_as_code(10)
            new_user = CustomAnonymousUser.objects.create_user(
                anonymous_key = new_unique_anonymous_key, 
                is_active=True
            )
            token_obj, _ = Token.objects.get_or_create(user = new_user)
            return Response({'token': token_obj.key
                             , 'anonymousKey': new_unique_anonymous_key}
                             , status = status.HTTP_201_CREATED)

        except Exception as e:
            print(str(e))
            return Response("error", status = status.HTTP_400_BAD_REQUEST)

class DeleteCustomAnonymousUserView(views.APIView):
    def delete (self, request, format = None):
        try:
            user = request.user
            user.delete()
            return Response("user deleted!", status = status.HTTP_200_OK)
        except Exception as e:
            print (str(e))
            return Response("error", status = status.HTTP_400_BAD_REQUEST)




@permission_classes((AllowAny,))
class AnonymousKeyBackupValidationView(views.APIView):
    def post(self, request, format=None):
        try:
            key = request.data.get('key')
            if (key and not(key is None)):
                #print(type(key))
                key = key.strip()
                user = CustomAnonymousUser.objects.get(anonymous_key = key)
                
                if user and user.id:
                    token_obj, _ = Token.objects.get_or_create(user = user)

                    return Response({'token': token_obj.key
                            , 'anonymousKey': user.anonymous_key}
                            , status = status.HTTP_200_OK)
                else:
                    return Response('error', status = status.HTTP_400_BAD_REQUEST)
                
            else:
                return Response('error', status = status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(str(e))
            return Response('error', status = status.HTTP_400_BAD_REQUEST)