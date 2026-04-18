import streamlit as st
import language_tool_python
import textstat

st.title("English Writing App")

st.write("Enter your English text below for grammar checking and readability analysis.")

text = st.text_area("Your text:", height=200)

if text.strip():
    st.subheader("Analysis Results")

    # Grammar Check
    st.write("### Grammar Check")
    try:
        tool = language_tool_python.LanguageTool('en-US')
        matches = tool.check(text)

        if matches:
            # Highlight issues in the text
            highlighted_text = text
            offset = 0
            for match in matches:
                start = match.offset + offset
                end = start + match.error_length
                error_text = highlighted_text[start:end]
                suggestion = ', '.join(match.replacements) if match.replacements else "No suggestion"
                highlight = f"<span style='color:red' title='Suggestion: {suggestion}'>{error_text}</span>"
                highlighted_text = highlighted_text[:start] + highlight + highlighted_text[end:]
                offset += len(highlight) - len(error_text)
            
            st.markdown("### Highlighted Text with Issues")
            st.markdown(highlighted_text, unsafe_allow_html=True)
            
            st.warning(f"Found {len(matches)} potential issues:")
            for match in matches[:10]:  # Limit to first 10 suggestions
                st.write(f"- **{match.rule_id}**: {match.message}")
                if match.replacements:
                    st.write(f"  Suggested: {', '.join(match.replacements[:3])}")
        else:
            st.success("No grammar issues detected!")
    except Exception as e:
        st.error(f"Error in grammar check: {str(e)}")

    # Readability Statistics
    st.write("### Readability Statistics")
    try:
        flesch_score = textstat.flesch_reading_ease(text)
        grade_level = textstat.flesch_kincaid_grade(text)
        sentence_count = textstat.sentence_count(text)
        word_count = textstat.lexicon_count(text, removepunct=True)

        st.metric("Flesch Reading Ease", f"{flesch_score:.1f}")
        st.metric("Grade Level", f"{grade_level:.1f}")
        st.metric("Word Count", word_count)
        st.metric("Sentence Count", sentence_count)

        # Interpretation
        if flesch_score >= 90:
            ease = "Very Easy"
        elif flesch_score >= 80:
            ease = "Easy"
        elif flesch_score >= 70:
            ease = "Fairly Easy"
        elif flesch_score >= 60:
            ease = "Standard"
        elif flesch_score >= 50:
            ease = "Fairly Difficult"
        elif flesch_score >= 30:
            ease = "Difficult"
        else:
            ease = "Very Difficult"

        st.write(f"**Readability Level**: {ease}")

    except Exception as e:
        st.error(f"Error in readability analysis: {str(e)}")

else:
    st.info("Please enter some text to analyze.")

st.markdown("---")
st.write("Built with Streamlit, LanguageTool, and TextStat")
