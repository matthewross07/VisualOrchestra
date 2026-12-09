#!/bin/bash
# USGS 3DEP elevation around the Hubbard Brook experimental watersheds (UTM 19N, 2 m), written to ~/.cache/hb_film/dem.f32
mkdir -p ~/.cache/hb_film && cd ~/.cache/hb_film
curl -s -o dem.tif "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage?bbox=279500,4867500,283500,4871500&bboxSR=26919&imageSR=26919&size=2000,2000&format=tiff&pixelType=F32&interpolation=RSP_BilinearInterpolation&f=image"
Rscript -e 'library(terra); m<-as.matrix(rast("dem.tif"),wide=TRUE); writeBin(as.numeric(t(m)),"dem.f32",size=4)'
