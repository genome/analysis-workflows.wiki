
Documentation for filter_vcf_docm.cwl
=====================================


**This page is auto-generated. Do not edit.**
# Overview


Filter variants from the DoCM detector
# Docker Requirement


mgibio/cle:v1.4.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|docm_raw_variants|||File||
|normal_bam|||File||
|tumor_bam|||File||
|filter_docm_variants|||boolean||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|docm_filtered_variants|||File||
