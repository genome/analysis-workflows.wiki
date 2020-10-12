
Documentation for picard_merge_vcfs.cwl
=======================================


**This page is auto-generated. Do not edit.**
# Overview


Picard MergeVcfs
# Docker Requirement


broadinstitute/gatk:4.1.8.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|merged_vcf_basename|||string?||
|sequence_dictionary|||['string', 'File', 'null']||
|vcfs|||{'type': 'array', 'items': 'File', 'inputBinding': {'prefix': '-I'}}||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|merged_vcf|||File|['.tbi']|
