import krita
from .spritesheetgeneratorextension import SpritesheetGeneratorExtension

krita.Krita.instance().addExtension(SpritesheetGeneratorExtension(krita.Krita.instance()))
