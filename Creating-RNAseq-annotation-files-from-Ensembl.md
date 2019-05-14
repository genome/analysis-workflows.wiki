This is a rough script showing the necessary files and the commands to create them.

    ens_version=95
    genome_ref_build_dir=/gscmnt/gc2560/core/model_data/01b6db5e23924e738efc3e398838bf12/build0b5a8d3795254ae9bd6fa80420656257/
    
    # make a directory structure to hold the results:
    mkdir -p GRC-mouse-build38_mouse_${ens_version}_38/rna_seq_annotation/hisat2.1.0_index
    cd GRC-mouse-build38_mouse_${ens_version}_38
    for i in all_sequences.fa all_sequences.fa.fai all_sequences.dict all_sequences.genome;do 
      if [[ -s $genome_ref_build_dir/$i ]];then 
        #linked twice for convenience, more than anything else
        ln -s $genome_ref_build_dir/$i
        ln -s $genome_ref_build_dir/$i hisat2.1.0_index/
      else
         echo "ERROR: reference file $i not found in $genome_ref_build_dir"
      fi
    done
    
    #get the GTF from ensembl
    wget ftp://ftp.ensembl.org/pub/release-${ens_version}/gtf/mus_musculus/Mus_musculus.GRCm38.${ens_version}.gtf.gz
    gunzip Mus_musculus.GRCm38.${ens_version}.gtf.gz
    
    #get the cDNA from ensembl
    wget 
ftp://ftp.ensembl.org/pub/release-${ens_version}/fasta/mus_musculus/cdna/Mus_musculus.GRCm38.cdna.all.fa.gz
    
    #create the kallisto index
    mkdir logs
    bsub -M 16000000 -R 'select[mem>16000] span[hosts=1] rusage[mem=16000]' -oo logs/kallisto_index.log -q research-hpc -a "docker(mgibio/rnaseq)" -J kallisto "kallisto index -i Mus_musculus.GRCm38.cdna.all.fa.kallisto.idx Mus_musculus.GRCm38.cdna.all.fa.gz"
 
    #make the refflat file
    /gscuser/cmiller/usr/bin/gtfToGenePred -genePredExt -geneNameAsName2 -ignoreGroupsWithoutExons Mus_musculus.GRCm38.${ens_version}.gtf /dev/stdout | awk 'BEGIN { OFS="\t"} {print $12, $1, $2, $3, $4, $5, $6, $7, $8, $9, $10}' 

    #make the ribosomal file
    cut -f 1-3 all_sequences.dict >Mus_musculus.GRCm38.${ens_version}.ribo_intervals
    grep rRNA Mus_musculus.GRCm38.${ens_version}.gtf | awk 'BEGIN{OFS="\t"}{print $1, $4-1, $5}' >>Mus_musculus.GRCm38.${ens_version}.ribo_intervals

    #make a hisat index
    #NOTE - if you're just updating the ensembl build and not the reference, you can skip this step and copy the other index over!
    cd hisat2.1.0_index
    bsub -M 16000000 -R 'select[mem>16000] span[hosts=1] rusage[mem=16000]' -p 8 -oo logs/hisat.log -q research-hpc -a "docker(mgibio/rnaseq)" -J hisat "/opt/hisat*/hisat2-build -p 8 $genome_ref_build_dir/all_sequences.fa hisat2.1.0_index/mm38"

    cd 