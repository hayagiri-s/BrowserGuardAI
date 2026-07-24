from urllib.parse import urlparse


class URLUtils:

    @staticmethod
    def get_domain(url):

        try:
            parsed = urlparse(url)

            domain = parsed.netloc.lower()

            if domain.startswith("www."):
                domain = domain[4:]

            return domain

        except:
            return "Unknown"