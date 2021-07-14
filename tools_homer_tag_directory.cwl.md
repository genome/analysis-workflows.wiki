
Documentation for homer_tag_directory.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


Creating the homer tag directory
# Introduction


homer annotation data is too large to include in the docker image, so it 
requires a directory to be mounted at /opt/homerdata/ containing
  - config.txt - homer configuration file with directories pointing to paths like "data/accession"
  - data - folder containing homer annotation data files
at WUSTL, this can be provided by providing the following in an analysis-project configuration:
  docker_volumes: "/gscmnt/gc2560/core/annotation_data/homer:/opt/homerdata"
or outside the pipelines:
  LSF_DOCKER_VOLUMES="$LSF_DOCKER_VOLUMES /gscmnt/gc2560/core/annotation_data/homer:/opt/homerdata"
for compute1, instead use the path `/storage1/fs1/bga/Active/gmsroot/gc2560/core/annotation_data/homer`

# Docker Requirement


mgibio/homer:4.11.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sam|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tag_directory|||Directory||
