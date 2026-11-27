from glyph import glyph
import matplotlib.pyplot as plt #There's almost certainly a better way than matplotlib but oh well
import numpy as np
import matplotlib.patheffects as pe
from collections.abc import Callable
from necklaces import default_generation
#from svg2tikz import convert_svg
import os
import bases
import line_shapes
import csv
import ast
import math


class appositionGlyph(glyph):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # subclass-specific initialization
        self.num = 2
        self.attr_num = 1
        self.base_fn = bases.polygon
        self.binary_array = np.zeros((self.attr_num,self.num),dtype = int)#recreate array
        self.text_file = self.text_file_base +"class2.csv"

        with open(self.text_file, newline="") as f:
            featurereader = csv.DictReader(f, skipinitialspace=True)
            for row in featurereader:
                if row["feature"] == "Glyphs":  # sentinel keyword
                    break
                word = row["feature"].strip()
                #call = row["call"].strip()   
                encoding = ast.literal_eval(row["encoding"].strip())
                self.attributes.append(word)
                self.encodings[word] = encoding
            glyphreader = csv.DictReader(f, skipinitialspace=True)
            for row in glyphreader:
                word = row['command'].strip()
                features = []
                for j in range(1, self.attr_num + 1):
                    feature = row[f'feature{j}'].strip()
                    rotation = int(row[f'rotation{j}'].strip())
                    features.append((feature, rotation))
                self.glyph_list[word] = features


    # def getLeftAnchor(self):
    #     x, y = self._base_points()
    #     height = np.max(y) - np.min(y)
    #     return (0,(np.min(y) + np.max(y)) / 2)
    
    # def getRightAnchor(self):
    #     x, y = self._base_points()
    #     height = np.max(y) - np.min(y)
    #     return (height/3,(np.min(y) + np.max(y)) / 2)
    
    # def getRightAscendingAnchor(self):
    #     return self.getRightAnchor()


if __name__ == "__main__":
    test_obj = appositionGlyph(
                     bases.line,
                     base_kwargs=[],
                     line_fn=line_shapes.straight,
                     line_kwargs=[])

    commands = list(test_obj.glyph_list.keys())
    test_obj.demoprint(commands, 2,2)





