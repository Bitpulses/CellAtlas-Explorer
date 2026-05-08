import streamlit as st

def enrichr_documents():
    st.markdown(
        """
        # Background Information
        ---
        ### What is a gene set?

        A *gene set* is a group of genes that share a common biological function. A gene set can be the product of a high-throughput experiment such as differential expression analysis of microarray or RNA-Seq data or it can be an annotated set created from prior knowledge.  
        
        Gene sets can be fuzzy or crisp. In a *crisp* set, an element is either a member of the set or not. In a *fuzzy* or *quantitative* set, an element has an associated value indicating a degree of membership. Enrichr accepts both crisp and fuzzy gene sets as input.  
        
        With fuzzy set input the membership is defined as 1 for full membership, and 0 for no membership. Hence if you have a ranked set of differentially expressed genes with p-values or fold-change values, you would need to convert these to membership values between 0 and 1, keeping the ranks and scaling as appropriate. In general, it is recommended that non-computational users should always submit crisp sets; this is because preparing a proper fuzzy set as input requires some computational skills and submitting a fuzzy set with the data not correctly transformed can lead to erroneous results.  
        ### What is enrichment analysis?
        
        *Enrichment analysis* is a computational method for inferring knowledge about an input gene set by comparing it to annotated gene sets representing prior biological knowledge.  
        
        Enrichment analysis checks whether an input set of genes significantly overlaps with annotated gene sets.  
        
        For more information, you can read this excellent review about enrichment analysis [[1]](http://www.ncbi.nlm.nih.gov/pubmed/19033363).  
        ### What is an enrichment term?
        
        Each gene set within the Enrichr database is associated with a functional term or an *enrichment term* such as a pathway, cell line, or disease. The output of Enrichr are ranked sets of terms, one set for each gene set library. The most highly ranked enrichment terms for the user's input gene set provide knowledge about the input set.  
        ### What is a gene set library?
        
        A *gene set library* is a set of related gene sets or enrichment terms.  
        
        Each enrichment term in Enrichr's results pages is organized by its gene set library. These libraries have been constructed from many sources such as published studies and major biological and biomedical online databases. Others have been created for and only available through Enrichr. For example, the ChEA 2015 library is a set of functional terms representing transcription factors profiled by ChIP-seq in mammalian cells. Each term is associated with a collection of putative targets inferred from the peaks identified in each ChIP-seq study.  
        ### What are the four enrichment result scores?
        
        Enrichr implements four scores to report enrichment results: *p-value*, *q-value*, *rank (Z-score)*, and *combined score*.  
        
        The **p-value** is computed using a standard statistical method used by most enrichment analysis tools: Fisher's exact test or the hypergeometric test. This is a binomial proportion test that assumes a binomial distribution and independence for probability of any gene belonging to any set.  
        
        The **q-value** is an adjusted p-value using the Benjamini-Hochberg method for correction for multiple hypotheses testing. You can read more about this method, and why it is needed here [[2]](http://www.jstor.org/stable/2346101).  
        
        The **odds ratio** is computed using this formula:  
        
        ```
        oddsRatio = (1.0 * a * d) / Math.max(1.0 * b * c, 1)
        ```
        
        where: `a` are the overlapping genes, `b` are the genes in the annotated set - overlapping genes, `c`- are the genes in the input set - overlapping genes, and `d`- are the 20,000 genes (or total genes in the background) - genes in the annotated set - genes in the input set + overlapping genes  
        
        Finally, the **combined score** is a combination of the p-value and odds ratio calculated by multiplying the two scores as follows:  
        
        ```
        c = -log(p) * oddsRatio
        ```
        
        Where `c` is the combined score, `p` is the p-value computed using Fisher's exact test, and `oddsRatio` is the odds ratio. The combined score provides a compromise between both methods and in several benchmarks we show that it reports the best rankings when compared with the other scoring schemes.  
        
        Enrichr provides all four options for sorting enriched terms.  
        ### How does Enrichr correct for multiple hypotheses?
        
        Enrichr uses the Benjamini-Hochberg (BH) procedure to account for this issue. We display the correct BH q-values in the tables and charts. The bar chart appears gray if it does not meet the cutoff of 0.05 before correction.  
        
        For details, see reference [[2]](http://www.jstor.org/stable/2346101).
        """
        )