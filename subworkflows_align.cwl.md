
Documentation for align.cwl
===========================


**This page is auto-generated. Do not edit.**
# Overview


Unaligned to aligned BAM
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|reference|||['string', 'File']|['.fai', '^.dict', '.amb', '.ann', '.bwt', '.pac', '.sa']|
|readgroup|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|tagged_bam|||File||

# Steps

|Name|CWL Run|
| :--- | :--- |
|align_and_tag|[tools/align_and_tag.cwl](https://github.com/genome/analysis-workflows/wiki/tools_align_and_tag.cwl)|
