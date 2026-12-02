---
title: "Emergency Resources"
layout: page
permalink: /resources/emergency-resources/
redirect_from:
  - /emergency-resources/
image: /assets/images/default-og-image.png
excerpt: "Emergency and crisis-support contacts for selected countries, plus international directories."
---

**If you or someone else is in immediate danger, call the local emergency service where you are.**

Use the country you are currently in, not the country where you normally live. If it is not listed, check local authorities for the emergency information. There is no single emergency number that works everywhere.

The international directories can help locate crisis support by country. They are not emergency dispatch services.

## Emergency Resources by Country

<table>
  <thead>
    <tr>
      <th>Country</th>
      <th>Service</th>
      <th>Contact Number</th>
    </tr>
  </thead>
  <tbody>
    {% assign row_class = "odd" %}
    {% for country in site.data.countries.countries %}
      {% assign service_count = country.services | size %}

      {% for service in country.services %}
        <tr class="{{ row_class }}">

          {% if forloop.first %}
            <td rowspan="{{ service_count }}"><strong>{{ country.name }}</strong></td>
          {% endif %}

          <td>{{ service.service }}</td>

          <td>

            {% case service.type %}

              {% when "url" %}
                <a href="{{ service.url }}" target="_blank" rel="noopener">
                  {{ service.url }}
                </a>

              {% when "phone" %}
                <a href="tel:{{ service.number }}">
                  {{ service.display }}
                </a>

              {% when "sms" %}
                <a href="sms:{{ service.number }}?body={{ service.message }}">
                  {{ service.display }}
                </a>

              {% when "multi" %}
                {% for opt in service.options %}

                  {% if opt.type == "phone" %}
                    <a href="tel:{{ opt.number }}">
                      {{ opt.display }}
                    </a>

                  {% elsif opt.type == "sms" %}
                    <a href="sms:{{ opt.number }}?body={{ opt.message }}">
                      {{ opt.display }}
                    </a>

                  {% endif %}

                  {% unless forloop.last %} / {% endunless %}

                {% endfor %}

            {% endcase %}

          </td>

      </tr>
      {% endfor %}

      {% if row_class == "odd" %}
        {% assign row_class = "even" %}
      {% else %}
        {% assign row_class = "odd" %}
      {% endif %}
    {% endfor %}
  </tbody>
</table>

_Note_: In case of a mental health emergency, please **seek immediate professional help.**

_Note_: If you notice any information missing or inaccurate on this page, please [contact us](/contact/).

