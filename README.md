# SAP HANA Audit Add-on for Splunk

**Download:** [TA-sap_hana_audit_for_splunk-1.0.0.tgz](https://github.com/zmour/TA-sap_hana_audit_for_splunk/raw/main/dist/TA-sap_hana_audit_for_splunk-1.0.0.tgz)

Audit trail of the SAP HANA database, and the state of its processes from SAPControl. Logons, rights, users and access to data, mapped to the CIM.

- Version: 1.0.0
- Author: Ali Zemour (ali.zemour@gmail.com)
- Works with: Splunk Cloud Platform, Splunk Enterprise 9.x and 10.x, Splunk Enterprise Security
- CIM data models: Alerts, Authentication, Change, Data Access

## Data collected

| Input | Source type | CIM |
|---|---|---|
| Processes of the database | `sap:hana:process` | Alerts |
| Same bucket input, forwarder or syslog | `sap:hana:audit` | Authentication, Change, Data Access |

## Install

1. Install the add-on on the search heads. On Splunk Enterprise with a distributed setup, install it on the heavy forwarder that runs the inputs and on the indexers too.
2. Splunk Cloud: install it from the app browser, inputs run on the search head (Victoria Experience) or on the IDM (Classic Experience).

## Get access to the source

On the forwarder that reads the files, install this add-on too: it holds the format of the records.

1. In HANA, turn the audit on and create the audit policies: users, roles, system configuration, and access to sensitive tables.
2. Send the audit trail to syslog, and give its lines the source type `sap:hana:audit`. Your syslog server must remove the syslog header, or start the line at the date.
3. Set the time zone of the server with `TZ` in local/props.conf.
4. For the processes, create an account for the instance of the database.

## Configure

1. Open the add-on, then **Configuration > Account > Add**. Secrets are encrypted by Splunk.
2. If your Splunk server goes through a proxy, fill in **Configuration > Proxy**. Every call of the add-on uses it.
3. Open **Inputs > Create New Input**, choose the account, the index and the interval.

## Check

```
sourcetype IN ("sap:hana:audit", "sap:hana:process") | stats count by sourcetype, event_class
```

Logs of the add-on: `index=_internal source=*ta-sap_hana_audit_for_splunk*`. Set the level to DEBUG in **Configuration > Logging** for details.

## How the collection works

- The position is kept in the KV store: a restart neither loses nor repeats events.
- HTTP 429 and 5xx answers are retried up to 5 times, with the delay asked by the service (Retry-After).
- If a poll fails half-way, the next one fills the gap. Delivery is at least once.
- Only https is allowed, and redirects are refused so that a credential never reaches another host.

## Third-party software

requests, urllib3, certifi, idna, charset-normalizer, PySocks, solnlib, splunktaucclib, splunk-sdk, defusedxml, sortedcontainers. Their licenses are in the `lib` folder.

SAP HANA is a trademark of its owner. This add-on is not affiliated with or endorsed by SAP HANA.

## License

Apache-2.0. Bundled libraries keep their own license.

## Release notes 1.0.1

- Fixed: the bundled Python libraries now work with both Python 3.9 and Python 3.13. Version 1.0.0 failed to start on Python 3.9.

## Screenshots

The values are samples.

![Inputs](.github/screenshots/1_inputs.png)

![New input](.github/screenshots/2_new_input.png)

![Account](.github/screenshots/3_account.png)

![New account](.github/screenshots/4_new_account.png)

![Proxy](.github/screenshots/5_proxy.png)
