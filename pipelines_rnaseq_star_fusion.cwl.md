
Documentation for rnaseq_star_fusion.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


STAR-RNA-Seq alignment and transcript/gene abundance workflow
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|instrument_data_bams|||File[]||
|outsam_attrrg_line|||string[]||
|star_genome_dir|||Directory||
|gtf_file|||File||
|trimming_adapters|||File||
|trimming_adapter_trim_end|||string||
|trimming_adapter_min_overlap|||int||
|trimming_max_uncalled|||int||
|trimming_min_readlength|||int||
|kallisto_index|||File||
|gene_transcript_lookup_table|||File||
|strand|||string?||
|refFlat|||File||
|ribosomal_intervals|||File||
|sample_name|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|final_bam|||File|['.bai']|
|star_fusion_out|||File||
|star_junction_out|||File||
|stringtie_transcript_gtf|||File||
|stringtie_gene_expression_tsv|||File||
|transcript_abundance_tsv|||File||
|transcript_abundance_h5|||File||
|gene_abundance|||File||
|metrics|||File||
|chart|||File||
|fusion_evidence|||File||
