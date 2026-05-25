"""
feedback.py
===========
Client-side feedback widget using EmailJS.

To activate:
  1. Sign up at https://www.emailjs.com
  2. Create a service + template + public key.
  3. Put the three IDs in .streamlit/secrets.toml under [emailjs].
  4. The widget will auto-render below.

If secrets are missing the widget falls back to a placeholder note so the
app still runs cleanly during local development.
"""

import streamlit as st
import streamlit.components.v1 as components


EMAILJS_TEMPLATE = """
<script type="text/javascript"
        src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js">
</script>
<script type="text/javascript">
  (function() {{
    emailjs.init({{ publicKey: "{public_key}" }});
  }})();
</script>

<div style="font-family: system-ui, sans-serif; max-width: 520px;">
  <h4 style="margin-bottom: 8px;">💬 Send feedback</h4>
  <p style="font-size: 13px; color: #666; margin-top: 0;">
    We read every message. Tell us how AICOOK can be more useful or safer.
  </p>

  <input id="fb_name" type="text" placeholder="Your name (optional)"
         style="width: 100%; padding: 8px; margin-bottom: 8px;
                border: 1px solid #ccc; border-radius: 4px;" />

  <input id="fb_email" type="email" placeholder="Your email (optional)"
         style="width: 100%; padding: 8px; margin-bottom: 8px;
                border: 1px solid #ccc; border-radius: 4px;" />

  <textarea id="fb_msg" rows="4" placeholder="Your feedback..."
            style="width: 100%; padding: 8px; margin-bottom: 8px;
                   border: 1px solid #ccc; border-radius: 4px;
                   resize: vertical;"></textarea>

  <button onclick="sendFeedback()"
          style="background: #B8350E; color: white; border: none;
                 padding: 10px 18px; border-radius: 4px; cursor: pointer;
                 font-size: 14px;">
    Send
  </button>
  <span id="fb_status" style="margin-left: 10px; font-size: 13px;"></span>
</div>

<script>
function sendFeedback() {{
  var name = document.getElementById('fb_name').value;
  var email = document.getElementById('fb_email').value;
  var msg = document.getElementById('fb_msg').value;
  var status = document.getElementById('fb_status');

  if (!msg.trim()) {{
    status.style.color = '#B71C1C';
    status.innerText = 'Please write a message first.';
    return;
  }}

  status.style.color = '#666';
  status.innerText = 'Sending...';

  emailjs.send("{service_id}", "{template_id}", {{
    from_name: name || 'Anonymous',
    from_email: email || 'no-reply@aicook.app',
    message: msg,
    source: 'AICOOK'
  }}).then(function() {{
    status.style.color = '#1B5E20';
    status.innerText = 'Thanks! Feedback sent.';
    document.getElementById('fb_msg').value = '';
  }}, function(err) {{
    status.style.color = '#B71C1C';
    status.innerText = 'Failed to send. ' + (err.text || '');
  }});
}}
</script>
"""


def render_feedback_widget():
    try:
        cfg = st.secrets["emailjs"]
        html = EMAILJS_TEMPLATE.format(
            public_key=cfg["public_key"],
            service_id=cfg["service_id"],
            template_id=cfg["template_id"],
        )
        components.html(html, height=380)
    except (KeyError, FileNotFoundError):
        st.info(
            "💬 **Feedback widget inactive** — add `[emailjs]` keys to "
            "`.streamlit/secrets.toml` to enable. See `README.md`."
        )
