class GardenError(Exception):
    def __init__(self, message="error garden"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="error plant"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="error water"):
        super().__init__(message)


def check_error(test):
    if test is True:
        try:
            raise WaterError()
        except Exception as e:
            print(f"{e}")
    else:
        print("ok")


check_error(True)
