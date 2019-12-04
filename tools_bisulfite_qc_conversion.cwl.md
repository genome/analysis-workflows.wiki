
Documentation for bisulfite_qc_conversion.cwl
=============================================


**This page is auto-generated. Do not edit.**
# Overview


Biscuit QC: Bisulfite conversion rate.
# Docker Requirement


mgibio/biscuit:0.3.8.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|bam|||File||
|reference|||string||
|QCannotation|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|base_convertion|||File||
|read_convertion|||File||
|cph_retention|||File||
|cpg_retention|||File||
