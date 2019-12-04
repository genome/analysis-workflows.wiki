
Documentation for umi_align.cwl
===============================


**This page is auto-generated. Do not edit.**
# Overview


umi alignment
# Docker Requirement


mgibio/dna-alignment
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bam|||File||
|reference|||['string', 'File']|['.amb', '.ann', '.bwt', '.pac', '.sa']|

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|aligned_bam|||File|['^.bai']|
