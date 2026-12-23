"""API description of this add-on, read by ta_core."""
ADDON = "TA-sap_hana_audit_for_splunk"
ROOT = "ta_sap_hana_audit_for_splunk"
STREAMS = {'sap_hana_audit_processes': {'sourcetype': 'sap:hana:process',
                              'spec': {'handler': 'sapcontrol',
                                       'method_name': 'GetProcessList',
                                       'url': '{url}/',
                                       'time': 'collected_at'}}}
