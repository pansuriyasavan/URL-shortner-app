from core.models import Domain, CustomerDomain

class BrandMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":")[0]
        request.brand = None
        request.customer = None

        try:
            cd = CustomerDomain.objects.select_related("customer__brand").get(
                hostname=host, verified=True
            )
            request.customer = cd.customer
            request.brand = cd.customer.brand
        except CustomerDomain.DoesNotExist:
            try:
                domain = Domain.objects.select_related("brand").get(
                    hostname=host, verified=True
                )
                request.brand = domain.brand
            except Domain.DoesNotExist:
                pass

        return self.get_response(request)
