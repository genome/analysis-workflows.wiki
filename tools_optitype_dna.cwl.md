
Documentation for optitype_dna.cwl
==================================


**This page is auto-generated. Do not edit.**
# Overview


Run optitype on dna samples
# Docker Requirement


mgibio/immuno_tools-cwl:1.0.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|optitype_name||A prefix that will be used to name all files produced by the script|string?||
|cram||File to be HLA-typed|File||
|reference||Reference fasta used to make the cram|['string', 'File']|['.fai']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|optitype_tsv|||File||
|optitype_plot|||File||
