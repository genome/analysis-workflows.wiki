
Documentation for fastq_align_and_tag.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


align with bwa_mem and tag
# Docker Requirement


mgibio/alignment_helper-cwl:1.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq_1||fastq of sequence data (first read if paired end)|File||
|fastq_2||second read fastq for paired end data|File||
|readgroup||readgroup information for the BAM header|string||
|reference||bwa-indexed reference file|string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_bam|||stdout||
