# option 1
class Actor(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)


class Movie(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)
    actor = models.ForeignKey(Actor)


# Option 2
class Actor(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)


class Movie(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)
    actor = models.ManytoManyField(Actor)


# Option 3

class Actor(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)
    movie = models.ForeignKey(Movie)


class Movie(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)


# Option 4

class Actor(models.Model):
    name = models.CharField(max_length - 125, null=True, blank=True)


class Movie(models.Model):
    name = models.CharField(max_length=125, null=True, blank=True)


class MovieActor(models.Model):
    actor = models.ForeignKey(Actor)
    movie = models.ForeignKey(Movie)
