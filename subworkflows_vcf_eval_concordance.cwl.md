
Documentation for vcf_eval_concordance.cwl
==========================================


**This page is auto-generated. Do not edit.**
# Overview


Vcf concordance evaluation workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|reference|||['string', 'File']|['.fai', '^.dict']|
|roi_bed|||File||
|base_normal_cram|||File|['^.crai']|
|base_tumor_cram|||File|['^.crai']|
|base_vcf|||File|['.tbi']|
|query_normal_cram|||File|['^.crai']|
|query_tumor_cram|||File|['^.crai']|
|query_vcf|||File|['.tbi']|
|normal_sample_name|||string?||
|tumor_sample_name|||string?||
|output_dir|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|output_directory|||Directory||

# Steps

|Name|CWL Run|
| :--- | :--- |
|base_normal_cram_to_bam_and_index|[subworkflows/cram_to_bam_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_cram_to_bam_and_index.cwl)|
|base_tumor_cram_to_bam_and_index|[subworkflows/cram_to_bam_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_cram_to_bam_and_index.cwl)|
|query_normal_cram_to_bam_and_index|[subworkflows/cram_to_bam_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_cram_to_bam_and_index.cwl)|
|query_tumor_cram_to_bam_and_index|[subworkflows/cram_to_bam_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_cram_to_bam_and_index.cwl)|
|base_vcf_pass|[tools/select_variants.cwl](https://github.com/genome/analysis-workflows/wiki/tools_select_variants.cwl)|
|base_vcf_pass_roi|[tools/bedtools_intersect.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bedtools_intersect.cwl)|
|bgzip_and_index_base_pass_roi|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|query_vcf_pass|[tools/select_variants.cwl](https://github.com/genome/analysis-workflows/wiki/tools_select_variants.cwl)|
|query_vcf_pass_roi|[tools/bedtools_intersect.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bedtools_intersect.cwl)|
|bgzip_and_index_query_pass_roi|[subworkflows/bgzip_and_index.cwl](https://github.com/genome/analysis-workflows/wiki/subworkflows_bgzip_and_index.cwl)|
|combine_vcf|[tools/combine_variants_concordance.cwl](https://github.com/genome/analysis-workflows/wiki/tools_combine_variants_concordance.cwl)|
|base_normal_bam_readcount|[tools/bam_readcount.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_readcount.cwl)|
|base_tumor_bam_readcount|[tools/bam_readcount.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_readcount.cwl)|
|query_normal_bam_readcount|[tools/bam_readcount.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_readcount.cwl)|
|query_tumor_bam_readcount|[tools/bam_readcount.cwl](https://github.com/genome/analysis-workflows/wiki/tools_bam_readcount.cwl)|
|sompy|[tools/sompy.cwl](https://github.com/genome/analysis-workflows/wiki/tools_sompy.cwl)|
|vaf_report|[tools/eval_vaf_report.cwl](https://github.com/genome/analysis-workflows/wiki/tools_eval_vaf_report.cwl)|
|plot_output|[tools/somatic_concordance_graph.cwl](https://github.com/genome/analysis-workflows/wiki/tools_somatic_concordance_graph.cwl)|
|gather_to_sub_directory|[tools/gather_to_sub_directory.cwl](https://github.com/genome/analysis-workflows/wiki/tools_gather_to_sub_directory.cwl)|
