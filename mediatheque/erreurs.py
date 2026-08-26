class MediathequeError(Exception):
    pass


class DocumentIndisponible(MediathequeError):
    pass


class TropDEmprunts(MediathequeError):
    pass


class DocumentInconnu(MediathequeError):
    pass