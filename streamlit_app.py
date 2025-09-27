import streamlit as st
import pandas as pd
import re
import numpy as np
import io # For handling file uploads in memory
for self-containment.
def process_excel_to_categorized_csv(input_df):
with leading zeros,
return errors_log.
\par \hich\af31506\dbch\af31505\loch\f31506     target_columns = \{
\par \hich\af31506\dbch\af31505\loch\f31506     column_mapping = \{
\par \hich\af31506\dbch\af31505\loch\f31506     df = input_df.copy() # Work on a copy to not modify the original input DataFrame
\par \hich\af31506\dbch\af31505\loch\f31506     df.columns = [col.strip() for col in df.columns]
for existing columns based on the mapping
\par \hich\af31506\dbch\af31505\loch\f31506     df = df.rename(columns=\{col: column_mapping[col] for col in df.columns if col in column_mapping\})
with NaN if missing
for col_na\hich\af31506\dbch\af31505\loch\f31506 me in target_columns.keys():
if col_name not in df.columns:
st.warning(f"Target column '\{col_name\}' not found in input data. Creating with empty values.")
\par \hich\af31506\dbch\af31505\loch\f31506             df[col_name] = np.nan # Use np.nan for numerical columns, which will be handled by type conversion
\par \hich\af31506\dbch\af31505\loch\f31506     df_processed = df[list(target_columns.keys())].copy()
\par \hich\af31506\dbch\af31505\loch\f31506     errors_log = []
for col_name, config in target_co\hich\af31506\dbch\af31505\loch\f31506 lumns.items():
\par \hich\af31506\dbch\af31505\loch\f31506         original_col_series = df_processed[col_name].copy() # Keep original for error messages
\par \hich\af31506\dbch\af31505\loch\f31506         if config['type'] == 'int':
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = pd.to_numeric(df_processed[col_name], errors='coerce')
\par \hich\af31506\dbch\af31505\loch\f31506             nan_rows_after_numeric_conversion = df_processed[df_processed[col_name].isna()].index
for idx in nan_rows_after_numeric_conversion:
if not pd.isna(original_col_series.loc[idx]): # Only log if it was not already NaN
with a default or flag.
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed = df_processed.dropna(subset=[col_name])
for safer operations
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = df_processed[col_name].a\hich\af31506\dbch\af31505\loch\f31506 stype(pd.Int64)
if 'max_digits' in config:
for length check, handle potential NaNs before string conversion
\par \hich\af31506\dbch\af31505\loch\f31506                 numeric_series_str = df_processed[col_name].dropna().astype(str)
\par \hich\af31506\dbch\af31505\loch\f31506                 invalid_length_mask = numeric_series_str.str.len() > config['max_digits']
if invalid_length_mask.any():
\par \hich\af31506\dbch\af31505\loch\f31506                     original_indices_of_invalid_length = df_processed.loc[invalid_length_mask.index[invalid_length_mask], col_name].index
for idx in original_indices_of_invalid_length:
\par \hich\af31506\dbch\af31505\loch\f31506                         original_value_for_error = original_col_series.loc[idx] if idx in original_col_series.index else 'N/A'
\par \hich\af31506\dbch\af31505\loch\f31506                     df_processed = df_processed[~invalid_length_mask] # Keep rows where length is valid
with leading zeros ---
if 'pad_to_length' in config and config['pad_to_length'] is not None:
\par \hich\af31506\dbch\af31505\loch\f31506                 df_processed[col_name] = df_processed[col_name].apply(
if pd.notna(x) else np.nan
\par \hich\af31506\dbch\af31505\loch\f31506         elif config['type'] == 'float':
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = pd.to_numeric(df_processed[col_name], errors='coerce')
\par \hich\af31506\dbch\af31505\loch\f31506             nan_rows = df_processed[df_processed[col_name].isna()].index
for idx in nan_rows:
if not pd.isna(original_col_series.loc[idx]):
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed = df_processed.dropna(subset=[col_name])
\par \hich\af31506\dbch\af31505\loch\f31506         elif config['type'] == 'datetime':
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = pd.to_datetime(df_proc\hich\af31506\dbch\af31505\loch\f31506 essed[col_name], errors='coerce', dayfirst=True)
\par \hich\af31506\dbch\af31505\loch\f31506             nan_rows = df_processed[df_processed[col_name].isna()].index
for idx in nan_rows:
if not pd.isna(original_col_series.loc[idx]):
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed = df_processed.dropna(subset=[col_name])
for CSV output
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = df_processed[col_name].dt.strftime('%Y-%m-%d %H:%M:%S')
\par \hich\af31506\dbch\af31505\loch\f31506         elif config['type'] == 'str':
\par \hich\af31506\dbch\af31505\loch\f31506             df_processed[col_name] = df_processed[col_name].astype(str).replace('nan', '')
return df_processed, errors_log
\par \hich\af31506\dbch\af31505\loch\f31506 st.set_page_config(layout="wide") # Use wide layout for better data display
st.title("Excel to Categorized CSV Converter }{\rtlch\fcs1 \af44 \ltrch\fcs0 \f44\insrsid13335329 \loch\af44\dbch\af31505\hich\f44 \u-10178\'3f\u-8938\'3f}{\rtlch\fcs1 \af0 \ltrch\fcs0 \insrsid13335329 
st.markdown("Upload your Excel file, and this agent will categorize, validate, and convert its data into a standardized CSV format with 5 specific columns.")
\par \hich\af31506\dbch\af31505\loch\f31506 uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])
if uploaded_file is not None:
st.info("File uploaded successfully! Click 'Process Data' to convert.")
try:
\par \hich\af31506\dbch\af31505\loch\f31506         original_df = pd.read_excel(uploaded_file)
st.subheader("1.\hich\af31506\dbch\af31505\loch\f31506  Original Data Preview")
st.dataframe(original_df.head())
st.write(f"Original file has \{original_df.shape[0]\} rows and \{original_df.shape[1]\} columns.")
if st.button("Process Data"):
st.subheader("2. Processing Data...")
with st.spinner("Processing your Excel file, please wait..."):
\par \hich\af31506\dbch\af31505\loch\f31506                 processed_df, errors = process_excel_to_categorized_csv(original_df)
st.success("Processing Complete!")
st.subheader("3. Processed Data Preview (Categorized & Validated)")
if not processed_df.empty:
st.dataframe(processed_df.head(10)) # Show more rows to see padding
st.write(f"Processed data has \{processed_df.shape[0]\} rows and \{processed_df.shape[1]\} columns.")
for CS\hich\af31506\dbch\af31505\loch\f31506 V
\par \hich\af31506\dbch\af31505\loch\f31506                 csv_buffer = io.StringIO()
\par \hich\af31506\dbch\af31505\loch\f31506                 processed_df.to_csv(csv_buffer, index=False)
st.download_button(
\par \hich\af31506\dbch\af31505\loch\f31506                     label="Download Processed CSV",
\par \hich\af31506\dbch\af31505\loch\f31506                     data=csv_buffer.getvalue(),
\par \hich\af31506\dbch\af31505\loch\f31506                     file_name="categorized_output.csv",
\par \hich\af31506\dbch\af31505\loch\f31506                     mime="text/csv",
\par \hich\af31506\dbch\af31505\loch\f31506                     help="Click to download the processed data as a CSV file."
else:
st.warning("No data rows remained after proces\hich\af31506\dbch\af31505\loch\f31506 sing and error filtering.")
st.subheader("4. Processing Log & Errors")
if errors:
st.error("}{\rtlch\fcs1 \af44 \ltrch\fcs0 \f44\insrsid13335329 \loch\af44\dbch\af31505\hich\f44 \u10071\'3f}{\rtlch\fcs1 \af0 \ltrch\fcs0 \insrsid13335329 \hich\af31506\dbch\af31505\loch\f31506 
for error in errors:
st.write(f"- \{error\}")
st.markdown("---")
st.warning("Rows with critical errors (e.g., non-numeric IDs, invalid dates) were dropped.")
else:
st.success("}{\rtlch\fcs1 \af44 \ltrch\fcs0 \f44\insrsid13335329 \loch\af44\dbch\af31505\hich\f44 \u9989\'3f}{\rtlch\fcs1 \af0 \ltrch\fcs0 \insrsid13335329 \hich\af31506\dbch\af31505\loch\f31506 
except Exception as e:
st.error(f"An error occurred while reading or processing the Excel file: \{e\}")
st.write("Please ensure it's a valid Excel format.")
else:
st.info("Upload an Excel file (.xlsx or .xls) to begin.")}{\rtlch\fcs1 \af0 \ltrch\fcs0 \insrsid11101954 
except \lsdqformat1 \lsdpriority0 \lsdlocked0 Normal;\lsdqformat1 \lsdpriority9 \lsdlocked0 heading 1;