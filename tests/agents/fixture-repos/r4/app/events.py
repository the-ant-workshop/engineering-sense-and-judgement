from vendor.httpkit.client import Client

client = Client("https://events.example.internal")


def publish(event):
    return client.request("POST", "/events", body=event)
