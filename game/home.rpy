# One source per view. Crop horizontally on taller displays, keeping the focus in frame.
init -1 python:
    def home_view(filename, focus=.5, source_width=1672):
        h = config.screen_height
        width = min(source_width, round(941 * config.screen_width / h))
        return Transform("art/home/" + filename + ".png",
                         crop=(round((source_width - width) * focus), 0, width, 941),
                         xysize=(config.screen_width, h), nearest=True)

image bg home sleep = home_view("sleep")
image bg home wake = home_view("wake")
image bg home room = home_view("room")
image bg home drawer = home_view("drawer")
image bg home balcony = home_view("balcony")
image bg home hall = home_view("hall", .85, source_width=1671)
image bg home bath = home_view("bath", .2)
image bg home kitchen = home_view("kitchen")
image bg home keys = home_view("keys")
image bg home window = home_view("window")

# Same camera for the first two moments of waking up.
image bg home drowsy = Transform(home_view("wake"), blur=15, matrixcolor=BrightnessMatrix(-.14))
