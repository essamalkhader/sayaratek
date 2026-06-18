def unread_messages_count(request):
    if request.user.is_authenticated:
        try:
            from chat.models import Message
            count = Message.objects.filter(
                conversation__in=(
                    request.user.buyer_conversations.all() |
                    request.user.seller_conversations.all()
                ),
                is_read=False
            ).exclude(sender=request.user).count()
            return {'unread_count': count}
        except Exception:
            return {'unread_count': 0}
    return {'unread_count': 0}