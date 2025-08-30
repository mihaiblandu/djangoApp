from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from datetime import datetime

from api.models import Post


@swagger_auto_schema(
    method='get',
    operation_description="Get a simple test message",
    responses={
        200: openapi.Response(
            description="Success",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'message': openapi.Schema(type=openapi.TYPE_STRING),
                    'timestamp': openapi.Schema(type=openapi.TYPE_STRING),
                }
            )
        )
    },
    tags=['Test API']
)
@api_view(['GET'])
def test_api(request):
    return Response({
        'message': 'Hello from API!',
        'timestamp': datetime.now().isoformat()
    })


@swagger_auto_schema(
    method='post',
    operation_description="Echo back the data you send",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'name': openapi.Schema(type=openapi.TYPE_STRING),
            'message': openapi.Schema(type=openapi.TYPE_STRING),
        }
    ),
    responses={200: 'Success'},
    tags=['Test API']
)
@api_view(['POST'])
def echo_api(request):
    return Response({
        'echo': request.data,
        'method': 'POST'
    })


# FIXED: Removed request_body and fixed the function
@swagger_auto_schema(
    method='get',
    operation_description="Get all posts",
    manual_parameters=[
        openapi.Parameter(
            'limit',
            openapi.IN_QUERY,
            description="Limit number of posts",
            type=openapi.TYPE_INTEGER
        ),
    ],
    responses={
        200: openapi.Response(
            description="Success",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'message': openapi.Schema(type=openapi.TYPE_STRING),
                    'posts': openapi.Schema(
                        type=openapi.TYPE_ARRAY,
                        items=openapi.Schema(
                            type=openapi.TYPE_OBJECT,
                            properties={
                                'id': openapi.Schema(type=openapi.TYPE_INTEGER),
                                'title': openapi.Schema(type=openapi.TYPE_STRING),
                                'content': openapi.Schema(type=openapi.TYPE_STRING),
                            }
                        )
                    ),
                    'count': openapi.Schema(type=openapi.TYPE_INTEGER),
                }
            )
        )
    },
    tags=['Posts API']
)
@api_view(['GET'])
def posts_api(request):
    # Get query parameters
    limit = request.GET.get('limit')

    # Get posts
    posts = Post.objects.all()
    if limit:
        posts = posts[:int(limit)]

    # Serialize posts data
    posts_data = []
    for post in posts:
        posts_data.append({
            'id': post.id,
            'title': post.title if hasattr(post, 'title') else str(post),
            'content': post.content if hasattr(post, 'content') else '',
            # Add other fields from your Post model
        })

    return Response({
        'message': 'Posts retrieved successfully',
        'posts': posts_data,
        'count': len(posts_data)
    })

@swagger_auto_schema(
    method='get',
    operation_description="Simple hello world endpoint",
    responses={200: 'Hello world message'},
    tags=['Utility']
)
@api_view(['GET'])
def hello(request):
    return HttpResponse('Hello, world!')