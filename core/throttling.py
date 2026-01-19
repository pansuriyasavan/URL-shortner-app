from rest_framework.throttling import SimpleRateThrottle

class BrandRateThrottle(SimpleRateThrottle):
    scope = "brand"

    def get_cache_key(self, request, view):
        if not hasattr(request, "brand"):
            return None
        return f"brand_{request.brand.id}"

    def get_rate(self):
        return f"{self.request.brand.rate_limit_per_minute}/min"
