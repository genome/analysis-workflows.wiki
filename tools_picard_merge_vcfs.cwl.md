
Documentation for picard_merge_vcfs.cwl
=======================================


**This page is auto-generated. Do not edit.**
# Overview


Picard MergeVcfs
# Docker Requirement


mgibio/picard-cwl:2.18.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|merged_vcf_basename|||string?||
|gvcfs|||{'type': 'array', 'items': 'File', 'inputBinding': {'prefix': 'I=', 'separate': False}}||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|merged_vcf|||File|['.tbi']|
