# ==============================================================================
# Project     : tcga-cptac-kafka-bioinformatics
# File        : tests/test_producers.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

# Create a simple test
"""Test producers module"""
import pytest
from unittest.mock import Mock, patch
from producers.tcga_downloader import TCGADownloader

def test_tcga_downloader_initialization():
    """Test TCGADownloader initialization"""
    downloader = TCGADownloader(bootstrap_servers='localhost:9092')
    assert downloader.gdc_api == "https://api.gdc.cancer.gov/"
    assert downloader.producer is not None

@patch('producers.tcga_downloader.requests.get')
def test_stream_clinical_data(mock_get):
    """Test streaming clinical data"""
    # Mock response
    mock_response = Mock()
    mock_response.json.return_value = {'data': 'test'}
    mock_get.return_value = mock_response
    
    downloader = TCGADownloader()
    downloader.producer = Mock()
    downloader.producer.send = Mock()
    downloader.producer.flush = Mock()
    
    downloader.stream_clinical_data()
    
    # Verify producer was called
    assert downloader.producer.send.called
    assert downloader.producer.flush.called

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

