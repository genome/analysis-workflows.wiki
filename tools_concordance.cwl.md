
Documentation for concordance.cwl
=================================


**This page is auto-generated. Do not edit.**
# Overview


Concordance checking between Tumor and Normal BAM
# Docker Requirement


brentp/somalier:v0.1.5
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|vcf|||File||
|reference|||['string', 'File']|['.fai', '^.dict']|
|bam_1|||File|['.bai']|
|bam_2|||File|['.bai']|
|bam_3|||File?|['.bai']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|somalier_pairs|||File||
|somalier_samples|||File||
