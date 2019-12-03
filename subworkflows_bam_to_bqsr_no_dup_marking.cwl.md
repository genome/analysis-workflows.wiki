
Documentation for bam_to_bqsr_no_dup_marking.cwl
================================================


**This page is auto-generated. Do not edit.**
# Overview


Unaligned BAM to BQSR and VCF
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bams|||File[]||
|readgroups|||string[]||
|reference|||string||
|dbsnp_vcf|||File|['.tbi']|
|mills|||File|['.tbi']|
|known_indels|||File|['.tbi']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_cram|||File|['.crai', '^.crai']|
