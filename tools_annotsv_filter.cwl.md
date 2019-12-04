
Documentation for annotsv_filter.cwl
====================================


**This page is auto-generated. Do not edit.**
# Overview


filter AnnotSV tsv output generated from a bcftools merged vcf
# Docker Requirement


python:3
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|all_CDS|||boolean?||
|annotsv_tsv|||File||
|filtering_frequency|||double?||
|ignore_pass_filter|||boolean?||
|output_tsv_name|||string?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|filtered_tsv|||File||
