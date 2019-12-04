
Documentation for filter_vcf_depth.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


filter variants at sites below a given sequence depth in each sample
# Docker Requirement


mgibio/depth-filter:0.1.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|minimum_depth|||int||
|sample_names|||string[]||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|depth_filtered_vcf|||File||
