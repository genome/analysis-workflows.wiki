
Documentation for cnvkit_vcf_export.cwl
=======================================


**This page is auto-generated. Do not edit.**
# Overview


Convert default cnvkit .cns output to standard vcf format
# Docker Requirement


etal/cnvkit:0.9.5
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|segment_filter||method for filtering/merging neighboring copy number segments|['null', {'type': 'enum', 'symbols': ['ampdel', 'ci', 'cn', 'sem']}]||
|cns_file|||File||
|male_reference|||boolean?||
|cnr_file|||File?||
|output_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|cnvkit_vcf|||File||
